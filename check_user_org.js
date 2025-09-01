import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

async function checkUserOrg() {
  try {
    // Find the admin user
    const user = await prisma.user.findUnique({
      where: { email: 'admin@admin.com' },
      include: {
        organizations: {
          include: {
            organization: true
          }
        }
      }
    });

    if (user) {
      console.log('✅ User found:', {
        id: user.id,
        email: user.email,
        session_id: user.session_id,
        organizations: user.organizations.length
      });

      user.organizations.forEach((userOrg, index) => {
        console.log(`Organization ${index + 1}:`, {
          id: userOrg.organization.id,
          name: userOrg.organization.name,
          role: userOrg.role
        });
      });
    } else {
      console.log('❌ User not found');
    }

    // Also check UserOrganization table directly
    const userOrgs = await prisma.userOrganization.findMany({
      where: { userId: user?.id },
      include: { organization: true }
    });

    console.log('Direct UserOrganization query:', userOrgs.length, 'results');

  } catch (error) {
    console.error('Error checking user org:', error);
  } finally {
    await prisma.$disconnect();
  }
}

checkUserOrg();