import { PrismaClient } from '@prisma/client';
import bcrypt from 'bcryptjs';

const prisma = new PrismaClient();

async function createAdmin() {
  try {
    // First, create an organization
    const organization = await prisma.organization.create({
      data: {
        name: 'Admin Organization',
        description: 'Default admin organization',
        domain: 'admin.local',
        website: 'https://admin.local',
        industry: 'Technology'
      }
    });

    console.log('Organization created:', organization.name);

    // Create admin user
    const adminUser = await prisma.user.create({
      data: {
        user_id: 'admin_001',
        email: 'admin@admin.com',
        password: await bcrypt.hash('admin123', 10), // Hashed password
        name: 'Admin User',
        isEmailVerified: true,
        isActive: true,
        lastLogin: new Date()
      }
    });

    console.log('Admin user created:', adminUser.email);

    // Link user to organization with ADMIN role
    const userOrg = await prisma.userOrganization.create({
      data: {
        userId: adminUser.id,
        organizationId: organization.id,
        role: 'ADMIN'
      }
    });

    console.log('User linked to organization with ADMIN role');

    console.log('\n✅ Admin account created successfully!');
    console.log('📧 Email: admin@admin.com');
    console.log('🔑 Password: admin123');
    console.log('🏢 Organization: Admin Organization');

  } catch (error) {
    console.error('Error creating admin account:', error);
  } finally {
    await prisma.$disconnect();
  }
}

createAdmin();